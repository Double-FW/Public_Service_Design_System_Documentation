# Date picker

Document ID: `PSDS-DOC-0019`

A date picker helps users select a single date.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="ds-form-group">
  <label class="ds-label" id="appointment-date-label" for="appointment-date">Appointment date</label>
  <div class="ds-hint" id="appointment-date-hint">mm/dd/yyyy</div>
  <div class="ds-date-picker">
    <input class="ds-input" id="appointment-date" name="appointment-date" aria-labelledby="appointment-date-label" aria-describedby="appointment-date-hint">
  </div>
</div>
```

### Code examples

``` html
<div class="ds-form-group">
  <label class="ds-label" id="appointment-date-label" for="appointment-date"
    >Appointment date</label
  >
  <div class="ds-hint" id="appointment-date-hint">mm/dd/yyyy</div>
  <div class="ds-date-picker">
    <input
      class="ds-input"
      id="appointment-date"
      name="appointment-date"
      aria-labelledby="appointment-date-label"
      aria-describedby="appointment-date-hint"
    />
  </div>
</div>
```

## Guidance

### When to use the date picker component

- **Scheduling.** When users need to schedule or record an event and benefit from the context of a calendar.
- **When the day of the week is important.** When knowing the day of the week helps users choose a specific date.

### When to consider something else

- **Familiar dates.** When asking users for a date they know well, or can look up without using a calendar (like a birthday), use [memorable date](memorable-date.md) fields.
- **When the day of the week is irrelevant.** If there’s no benefit to knowing the day of the week for a particular date, consider [memorable date](memorable-date.md) fields.

### Usability guidance

- **Describe the date format.** Provide a hint of `mm/dd/yyyy` to help users enter the proper date format if they opt not to use the date picker.
- **Always allow a user to type in the date manually.** Usability testing suggests some people prefer manually typing the date rather than using the calendar picker. Whenever possible, keep the keyboard active so people can enter in the date information without having to use the picker.

### Accessibility guidance

Test the date picker component in your own project.

The design system tested the date picker component for accessibility. You should test your implementation, too.

[Use date picker accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Auto-submission disrupts screen readers because they select each option as they read them.
- **Instructions for keyboard navigation** You can navigate this component using the following commands (Mac-equivalent commands are in parentheses):
  - Days use left and right arrows
  - Weeks use up and down arrows
  - Months by using <span class="kbd">page up</span> (<span class="kbd">fn + up arrow</span>) and <span class="kbd">page down</span> (<span class="kbd">fn + down arrow</span>)
  - Years by using <span class="kbd">shift + page up</span> (<span class="kbd">shift + fn + up arrow</span>) and <span class="kbd">shift + page down</span> (<span class="kbd">shift + fn + down arrow</span>)
  - <span class="kbd">Home</span> (<span class="kbd">fn + left arrow</span>) and <span class="kbd">End</span> (<span class="kbd">fn + right arrow</span>) keys navigate to the beginning and end of a week
- **Explain unavailable dates and controls.** Use date restrictions when only some dates are unavailable. Disable the entire picker only when users cannot enter any date, and explain how to make it available.
- **Choose the appropriate disabled state.** Native disabled date-picker controls are removed from the tab order. An initialised picker with `aria-disabled="true"` keeps its visible input and calendar button focusable; the design system makes the input read-only and prevents the calendar button from opening the calendar.

### Using the date picker component

- **Properties.** The following properties modify component functionality. These properties can be set or adjusted at any time before or after initialisation in order to have an effect.

  | Property          | Element          | Description                                                                                                                                                                                                                                  |
  |-------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | `data-min-date`   | .usa-date-picker | The date picker will not allow a date selection before this date. The date should be in the format `YYYY-MM-DD`. Typing in an earlier date will cause native form validation error. A default min date or `0000-01-01` is used as a default. |
  | `data-max-date`   | .usa-date-picker | The date picker will not allow a date selection after this date. The date should be in the format `YYYY-MM-DD`. Typing in a later date will cause native form validation error. There is no default maximum date.                            |
  | `data-range-date` | .usa-date-picker | The date picker will show a range selection from the range date. The date should be in the format `YYYY-MM-DD`.                                                                                                                              |

- <a id="psds-req-0006"></a>`PSDS-REQ-0006` **Initialisation properties.** The following properties update the component during initialization. These properties must be set before the component is initialised in order to have an effect.

  | Property               | Element          | Description                                                                                                                                    |
  |------------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
  | `required`             | input            | The date picker component will be required in terms of native form validation.                                                                 |
  | `disabled`             | input            | Disables the visible date input and calendar button. Both are removed from the tab order. Use the enable procedure to re-enable the component. |
  | `aria-disabled="true"` | input            | Keeps the visible date input and calendar button focusable while making the input read-only and preventing the calendar from opening.          |
  | `data-default-value`   | .usa-date-picker | The date picker input will set this value if it is a valid date. The date should be in the format `YYYY-MM-DD`.                                |

- **Procedures.** The following static procedures update the component after initialization. These are in addition to the primary methods referenced in the JS customisation documentation.

  | Procedure     | Parameters               | Description                                                                                                     |
  |---------------|--------------------------|-----------------------------------------------------------------------------------------------------------------|
  | `enable`      | .usa-date-picker element | The date picker component will be enabled.                                                                      |
  | `disable`     | .usa-date-picker element | Disables the visible date input and calendar button.                                                            |
  | `ariaDisable` | .usa-date-picker element | Makes the visible input read-only and prevents the calendar from opening while keeping both controls focusable. |

- **Set the disabled state before initialization.** Add `disabled` or `aria-disabled="true"` to the input inside `.ds-date-picker`. After initialisation, use `disable`, `ariaDisable`, or `enable` on the `.ds-date-picker` element to update both the visible input and calendar button. When switching from native disabled to `aria-disabled`, call `enable` before `ariaDisable`. The native `disabled` state omits the date value from form submission. The `aria-disabled` state keeps the date value in form submission.

#### Date picker settings

*This component has no settings.*

#### Date picker variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-date-picker";`
- **Dependencies:** `service-design-system-fonts`, `ds-icon`, `ds-input`

## Component semantics contract

Version 1.0 for web services. **Task:** Enter an appointment date. Source: PSDS-DOC-0019 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Give the date field a label and format hint. Name the calendar opener and expose the selected date.

| Trigger | Expected experience | Verification |
|---|---|---|
| Type a date or choose one in the calendar | Both routes produce the same displayed and submitted date. Closing the calendar restores a usable focus position. | Exercise this scenario in the host service and compare the observed result. |
| Enter an impossible date | Identify the field and explain the correction while preserving the attempted entry. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0163](#psds-test-0163) — Screen reader announces date picker fields and their purpose.
- [PSDS-TEST-0164](#psds-test-0164) — Screen reader announces date picker component and date selection status.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0149"></a>`PSDS-TEST-0149` <a id="psds-req-0175"></a>`PSDS-REQ-0175` **Touch target size for all clickable elements meets height and width requirements.** When you select any date picker element to inspect and review component code, you can see the total width of the touch target is at least 24 pixels wide and 24 pixels tall.

  WCAG [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)

- <a id="psds-test-0150"></a>`PSDS-TEST-0150` <a id="psds-req-0176"></a>`PSDS-REQ-0176` **Content doesn’t change before submission.** When you enter a date into the date picker, the date stays the same and content doesn’t change unless you take another action (e.g., you hit the submit button).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

- <a id="psds-test-0151"></a>`PSDS-TEST-0151` <a id="psds-req-0177"></a>`PSDS-REQ-0177` **Errors are clearly identified.** If you type in a date range in an incorrect format, the error is identified and described to you in the text.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.3.1 Error identification](https://www.w3.org/TR/WCAG21/#error-identification)

- <a id="psds-test-0152"></a>`PSDS-TEST-0152` <a id="psds-req-0178"></a>`PSDS-REQ-0178` **Text instructions for the date picker are clear.** When you view the date picker, you find clear, simple instructions in text for what type of date format is expected.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the date picker component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0153"></a>`PSDS-TEST-0153` <a id="psds-req-0179"></a>`PSDS-REQ-0179` **Date picker elements are visible and functional when screen is magnified.** When you zoom in to 200%, you can use the date picker components with no loss of information.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0154"></a>`PSDS-TEST-0154` <a id="psds-req-0180"></a>`PSDS-REQ-0180` **Using zoom does not obstruct the date picker.** When you zoom to 400%, you can see the date picker and options. It does not overlap with other content and no scrolling is needed.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the date picker component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the date picker.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0155"></a>`PSDS-TEST-0155` <a id="psds-req-0181"></a>`PSDS-REQ-0181` **Date picker elements are accessible using only keyboard.** When you use a keyboard, you can navigate in and out of all the date picker elements using only the keyboard (e.g., date entry fields, calendar buttons, date picker calendar).

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0156"></a>`PSDS-TEST-0156` <a id="psds-req-0182"></a>`PSDS-REQ-0182` **Date picker does not trap keyboard focus.** When you tab through the date picker with a keyboard, you can easily move in and out of the elements to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0157"></a>`PSDS-TEST-0157` <a id="psds-req-0183"></a>`PSDS-REQ-0183` **Focus follows logical content order.** When you tab through a date picker with a keyboard, focus on the input field and calendar button stays in logical order in relation to the other content.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0158"></a>`PSDS-TEST-0158` <a id="psds-req-0184"></a>`PSDS-REQ-0184` **Focus indicator is clearly visible.** When you use a keyboard to focus on the date picker entry field, button, and/or inside the calendar, you see a visible outline or other clear indication of focus for interactive elements.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0159"></a>`PSDS-TEST-0159` <a id="psds-req-0185"></a>`PSDS-REQ-0185` **Focus indicators have proper size, perimeter, and contrast.** When you use a keyboard to tab into a date picker, the focus indicator has proper size, perimeter and contrast.

  WCAG [2.4.13 Focus appearance (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)

- <a id="psds-test-0160"></a>`PSDS-TEST-0160` <a id="psds-req-0186"></a>`PSDS-REQ-0186` **Tabbing into the date picker doesn’t trigger a change of context.** When using a keyboard to select elements in the date picker, there is no change until you activate the component with the enter key or spacebar.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the date picker component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0161"></a>`PSDS-TEST-0161` <a id="psds-req-0187"></a>`PSDS-REQ-0187` **Screen reader announces date picker elements.** When you use a screen reader and navigate through a date picker, you hear you can edit the text input and open the calendar button.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0162"></a>`PSDS-TEST-0162` <a id="psds-req-0188"></a>`PSDS-REQ-0188` **Screen reader announces elements to match visual order on screen.** When you use a screen reader to tab into the date picker, elements are announced in the same order that they appear on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0163"></a>`PSDS-TEST-0163` <a id="psds-req-0189"></a>`PSDS-REQ-0189` **Screen reader announces date picker fields and their purpose.** When you navigate to the date entry field, you hear that the input expects the day, month and year.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0164"></a>`PSDS-TEST-0164` <a id="psds-req-0190"></a>`PSDS-REQ-0190` **Screen reader announces date picker component and date selection status.** When you use a screen reader with the date picker calendar, you hear the element labels, the role and the state. If there is a date already selected, you hear the selection.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
