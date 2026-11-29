# Date range picker

Document ID: `PSDS-DOC-0020`

A date range picker helps users select a range between two dates.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<div class="ds-date-range-picker">
  <div class="ds-form-group">
    <label class="ds-label" id="event-date-start-label" for="event-date-start">Event start date</label>
    <div class="ds-hint" id="event-date-start-hint">mm/dd/yyyy</div>
    <div class="ds-date-picker">
      <input class="ds-input" id="event-date-start" name="event-date-start" aria-labelledby="event-date-start-label" aria-describedby="event-date-start-hint">
    </div>
  </div>
  <div class="ds-form-group">
    <label class="ds-label" id="event-date-end-label" for="event-date-end">Event end date</label>
    <div class="ds-hint" id="event-date-end-hint">mm/dd/yyyy</div>
    <div class="ds-date-picker">
      <input class="ds-input" id="event-date-end" name="event-date-end" aria-labelledby="event-date-end-label" aria-describedby="event-date-end-hint">
    </div>
  </div>
</div>
```

### Code examples

``` html
<div class="ds-date-range-picker">
  <div class="ds-form-group">
    <label class="ds-label" id="event-date-start-label" for="event-date-start"
      >Event start date</label
    >
    <div class="ds-hint" id="event-date-start-hint">mm/dd/yyyy</div>
    <div class="ds-date-picker">
      <input
        class="ds-input"
        id="event-date-start"
        name="event-date-start"
        aria-labelledby="event-date-start-label"
        aria-describedby="event-date-start-hint"
      />
    </div>
  </div>
  <div class="ds-form-group">
    <label class="ds-label" id="event-date-end-label" for="event-date-end"
      >Event end date</label
    >
    <div class="ds-hint" id="event-date-end-hint">mm/dd/yyyy</div>
    <div class="ds-date-picker">
      <input
        class="ds-input"
        id="event-date-end"
        name="event-date-end"
        aria-labelledby="event-date-end-label"
        aria-describedby="event-date-end-hint"
      />
    </div>
  </div>
</div>
```

## Guidance

### When to use the date range picker component

- **Scheduling.** When users need to schedule or record an event and benefit from the context of a calendar.
- **When the day of the week is important.** When knowing the day of the week helps users choose a specific date.

### When to consider something else

- **When the day of the week is irrelevant.** If there’s no benefit to knowing the day of the week for a date or range, consider [memorable date](memorable-date.md) fields.

### Usability guidance

- **Describe the date format.** Provide a hint of `mm/dd/yyyy` to help users enter the proper date format if they opt not to use the date picker.
- **Always allow a user to type in the date manually.** Usability testing suggests some people prefer manually typing the date rather than using the calendar picker. Whenever possible, keep the keyboard active so people can enter in the date information without having to use the picker.

### Accessibility guidance

Test the date range picker component in your own project.

The design system tested the date range picker component for accessibility. You should test your implementation, too.

[Use date range picker accessibility tests](#accessibility-tests)

- **Customise form controls accessibly.** If you customise this component, ensure that it continues to meet the [accessibility requirements that apply to all form controls](form.md).
- **Avoid auto-submission.** Don’t use JavaScript to automatically submit the form (or do anything else) when an option is selected. Auto-submission disrupts screen readers because they select each option as they read them.
- **Explain unavailable dates and controls.** Use date restrictions when only some dates are unavailable. If a start or end date cannot be entered, explain why and how to make it available.
- **Choose the appropriate disabled state for each date picker.** Native disabled controls are removed from the tab order. An initialised date picker with `aria-disabled="true"` keeps its visible input and calendar button focusable; the design system makes the input read-only and prevents the calendar button from opening the calendar.

### Using the date range picker component

- **Properties.** The following properties modify component functionality. These properties can be set or adjusted at any time before or after initialisation in order to have an effect.

  | Property        | Element                | Description                                                                                                                                                                                                                                        |
  |-----------------|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | `data-min-date` | .usa-date-range-picker | The date range picker will not allow a date selection before this date. The date should be in the format `YYYY-MM-DD`. Typing in an earlier date will cause native form validation error. A default min date or `0000-01-01` is used as a default. |
  | `data-max-date` | .usa-date-range-picker | The date range picker will not allow a date selection after this date. The date should be in the format `YYYY-MM-DD`. Typing in an later date will cause native form validation error. There is no default maximum date.                           |

- <a id="psds-req-0007"></a>`PSDS-REQ-0007` **Initialisation properties.** The following properties update the component during initialization. These properties must be set before the component is initialised in order to have an effect.

  | Property               | Element          | Description                                                                                                                                                    |
  |------------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
  | `required`             | input            | The date picker component will be required in terms of native form validation.                                                                                 |
  | `disabled`             | input            | Disables the visible input and calendar button for this date picker. Both are removed from the tab order. Use the enable procedure to re-enable the component. |
  | `aria-disabled="true"` | input            | Keeps this date picker’s visible input and calendar button focusable while making the input read-only and preventing its calendar from opening.                |
  | `data-default-value`   | .usa-date-picker | The date picker input will set this value if it is a valid date. The date should be in the format `YYYY-MM-DD`.                                                |

- **Procedures.** The following static procedures update the component after initialization. These are in addition to the primary methods referenced in the JS customisation documentation.

  | Procedure     | Parameters               | Description                                                                                                                    |
  |---------------|--------------------------|--------------------------------------------------------------------------------------------------------------------------------|
  | `enable`      | .usa-date-picker element | The date picker component will be enabled.                                                                                     |
  | `disable`     | .usa-date-picker element | Disables this date picker’s visible input and calendar button.                                                                 |
  | `ariaDisable` | .usa-date-picker element | Makes this date picker’s visible input read-only and prevents its calendar from opening while keeping both controls focusable. |

- **Apply disabled states to the individual date pickers.** Before initialisation, put `disabled` or `aria-disabled="true"` on each date input that should be unavailable. After initialisation, use the [date picker procedures](date-picker.md#using-the-date-picker-component) on each `.ds-date-picker` element. When switching a picker from native disabled to `aria-disabled`, call `enable` before `ariaDisable`. Setting an attribute on the `.ds-date-range-picker` wrapper does not disable its controls. The native `disabled` state omits that picker’s date value from form submission. The `aria-disabled` state keeps the date value in form submission.

#### Date range picker settings

*This component has no settings.*

#### Date range picker variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-date-range-picker";`
- **Dependencies:** `ds-date-picker`

## Component semantics contract

Version 1.0 for web services. **Task:** Choose the dates of a stay. Source: PSDS-DOC-0020 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Group distinctly labelled start and end dates. Give each calendar control a name identifying the endpoint.

| Trigger | Expected experience | Verification |
|---|---|---|
| Choose the two endpoints | Expose both dates and make the active endpoint clear during selection. | Exercise this scenario in the host service and compare the observed result. |
| Enter an end date before the start | Explain the relationship at the affected fields and retain both entries for correction. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0179](#psds-test-0179) — Screen reader announces date range picker fields and their purpose.
- [PSDS-TEST-0180](#psds-test-0180) — Screen reader announces date range picker component and date selection status.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0165"></a>`PSDS-TEST-0165` <a id="psds-req-0191"></a>`PSDS-REQ-0191` **Touch target size for all clickable elements meets height and width requirements.** When you select any date range picker element to inspect and review component code, you can see the total width of the touch target is at least 24 pixels wide and 24 pixels tall.

  WCAG [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)

- <a id="psds-test-0166"></a>`PSDS-TEST-0166` <a id="psds-req-0192"></a>`PSDS-REQ-0192` **Content doesn’t change before submission.** When you enter a date into the date range picker, the date stays the same and content doesn’t change unless you take another action (e.g., you hit the submit button).

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.2.2 On Input](https://www.w3.org/TR/WCAG21/#on-input)

- <a id="psds-test-0167"></a>`PSDS-TEST-0167` <a id="psds-req-0193"></a>`PSDS-REQ-0193` **Errors are clearly identified.** If you type in a date range in an incorrect format, the error is identified and described to you in the text.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [3.3.1 Error identification](https://www.w3.org/TR/WCAG21/#error-identification)

- <a id="psds-test-0168"></a>`PSDS-TEST-0168` <a id="psds-req-0194"></a>`PSDS-REQ-0194` **Text instructions for the date range picker are clear.** When you view the date range picker, you find clear, simple instructions in text for what type of date format is expected.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the date range picker component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0169"></a>`PSDS-TEST-0169` <a id="psds-req-0195"></a>`PSDS-REQ-0195` **Date range picker elements are visible and functional when screen is magnified.** When you zoom in to 200%, you can use the date range picker components with no loss of information.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

- <a id="psds-test-0170"></a>`PSDS-TEST-0170` <a id="psds-req-0196"></a>`PSDS-REQ-0196` **Using zoom does not obstruct the date range picker.** When you zoom to 400%, you can see the date range picker and options. It does not overlap with other content and no scrolling is needed.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the date range picker component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the date range picker.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0171"></a>`PSDS-TEST-0171` <a id="psds-req-0197"></a>`PSDS-REQ-0197` **Date range picker elements are accessible using only keyboard.** When you use a keyboard, you can navigate in and out of all the date range picker elements using only the keyboard (e.g., date entry fields, calendar buttons, date range picker calendar).

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0172"></a>`PSDS-TEST-0172` <a id="psds-req-0198"></a>`PSDS-REQ-0198` **Date range picker does not trap keyboard focus.** When you tab through the date range picker with a keyboard, you can easily move in and out of the elements to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0173"></a>`PSDS-TEST-0173` <a id="psds-req-0199"></a>`PSDS-REQ-0199` **Focus follows logical content order.** When you tab through a date range picker with a keyboard, focus on the input field and calendar button stays in logical order in relation to the other content.

  WCAG [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)

- <a id="psds-test-0174"></a>`PSDS-TEST-0174` <a id="psds-req-0200"></a>`PSDS-REQ-0200` **Focus indicator is clearly visible.** When you use a keyboard to focus on the date range picker entry field, button, and/or inside the calendar, you see a visible outline or other clear indication of focus for interactive elements.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0175"></a>`PSDS-TEST-0175` <a id="psds-req-0201"></a>`PSDS-REQ-0201` **Focus indicators have proper size, perimeter, and contrast.** When you use a keyboard to tab into a date range picker, the focus indicator has proper size, perimeter and contrast.

  WCAG [2.4.13 Focus appearance (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)

- <a id="psds-test-0176"></a>`PSDS-TEST-0176` <a id="psds-req-0202"></a>`PSDS-REQ-0202` **Tabbing into the date range picker doesn’t trigger a change of context.** When using a keyboard to select elements in the date range picker, there is no change until you activate the component with the enter key or spacebar.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the date range picker component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0177"></a>`PSDS-TEST-0177` <a id="psds-req-0203"></a>`PSDS-REQ-0203` **Screen reader announces date range picker elements.** When you use a screen reader and navigate through a date range picker, you hear you can edit the text input and open the calendar button.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0178"></a>`PSDS-TEST-0178` <a id="psds-req-0204"></a>`PSDS-REQ-0204` **Screen reader announces elements to match visual order on screen.** When you use a screen reader to tab into the date range picker, elements are announced in the same order that they appear on the page.

  WCAG [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)

- <a id="psds-test-0179"></a>`PSDS-TEST-0179` <a id="psds-req-0205"></a>`PSDS-REQ-0205` **Screen reader announces date range picker fields and their purpose.** When you navigate to the date entry field, you hear that the input expects the day, month and year.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0180"></a>`PSDS-TEST-0180` <a id="psds-req-0206"></a>`PSDS-REQ-0206` **Screen reader announces date range picker component and date selection status.** When you use a screen reader with the date range picker calendars, you hear the element labels, the role and the state. If there is a date already selected, you hear the selection.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
