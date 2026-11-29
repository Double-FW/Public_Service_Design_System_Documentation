# Memorable date

Document ID: `PSDS-DOC-0034`

A select for month followed by two text fields is the easiest way for users to enter most dates.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<fieldset class="ds-fieldset">
  <legend class="ds-legend">Date of Birth</legend>
  <span class="ds-hint" aria-hidden="true" id="memorable-date-hint">Select a month. Enter 1 or 2 digits for the day and 4 digits for the
    year.</span>
  <div class="ds-memorable-date">
    <div class="ds-form-group ds-form-group--month ds-form-group--select">
      <label class="ds-label" for="memorable-date-month">Month</label>
      <span class="ds-hint ds-sr-only" id="memorable-date-month-hint">Select a month from the dropdown.</span>
      <select class="ds-select" id="memorable-date-month" name="memorable-date-month" aria-describedby="memorable-date-month-hint">
        <option value>- Select -</option>
        <option value="1">January</option>
        <option value="2">February</option>
        <option value="3">March</option>
        <option value="4">April</option>
        <option value="5">May</option>
        <option value="6">June</option>
        <option value="7">July</option>
        <option value="8">August</option>
        <option value="9">September</option>
        <option value="10">October</option>
        <option value="11">November</option>
        <option value="12">December</option>
      </select>
    </div>
    <div class="ds-form-group ds-form-group--day">
      <label class="ds-label" for="memorable-date-day">Day</label>
      <span class="ds-hint ds-sr-only" id="memorable-date-day-hint">Enter 1 or 2 digits for the day.</span>
      <input class="ds-input" aria-describedby="memorable-date-day-hint" id="memorable-date-day" name="memorable-date-day" maxlength="2" pattern="[0-9]*" inputmode="numeric" value="">
    </div>
    <div class="ds-form-group ds-form-group--year">
      <label class="ds-label" for="memorable-date-year">Year</label>
      <span class="ds-hint ds-sr-only" id="memorable-date-year-hint">Enter 4 digits for the year.</span>
      <input class="ds-input" aria-describedby="memorable-date-year-hint" id="memorable-date-year" name="memorable-date-year" minlength="4" maxlength="4" pattern="[0-9]*" inputmode="numeric" value="">
    </div>
  </div>
</fieldset>
```

### Code examples

``` html
<fieldset class="ds-fieldset">
  <legend class="ds-legend">Date of Birth</legend>
  <span class="ds-hint" aria-hidden="true" id="memorable-date-hint"
    >Select a month. Enter 1 or 2 digits for the day and 4 digits for the
    year.</span
  >
  <div class="ds-memorable-date">
    <div class="ds-form-group ds-form-group--month ds-form-group--select">
      <label class="ds-label" for="memorable-date-month">Month</label>
      <span class="ds-hint ds-sr-only" id="memorable-date-month-hint"
        >Select a month from the dropdown.</span
      >
      <select
        class="ds-select"
        id="memorable-date-month"
        name="memorable-date-month"
        aria-describedby="memorable-date-month-hint"
      >
        <option value>- Select -</option>
        <option value="1">January</option>
        <option value="2">February</option>
        <option value="3">March</option>
        <option value="4">April</option>
        <option value="5">May</option>
        <option value="6">June</option>
        <option value="7">July</option>
        <option value="8">August</option>
        <option value="9">September</option>
        <option value="10">October</option>
        <option value="11">November</option>
        <option value="12">December</option>
      </select>
    </div>
    <div class="ds-form-group ds-form-group--day">
      <label class="ds-label" for="memorable-date-day">Day</label>
      <span class="ds-hint ds-sr-only" id="memorable-date-day-hint"
        >Enter 1 or 2 digits for the day.</span
      >
      <input
        class="ds-input"
        aria-describedby="memorable-date-day-hint"
        id="memorable-date-day"
        name="memorable-date-day"
        maxlength="2"
        pattern="[0-9]*"
        inputmode="numeric"
        value=""
      />
    </div>
    <div class="ds-form-group ds-form-group--year">
      <label class="ds-label" for="memorable-date-year">Year</label>
      <span class="ds-hint ds-sr-only" id="memorable-date-year-hint"
        >Enter 4 digits for the year.</span
      >
      <input
        class="ds-input"
        aria-describedby="memorable-date-year-hint"
        id="memorable-date-year"
        name="memorable-date-year"
        minlength="4"
        maxlength="4"
        pattern="[0-9]*"
        inputmode="numeric"
        value=""
      />
    </div>
  </div>
</fieldset>
```

## Guidance

### When to use the memorable date component

- **Appropriate for most dates.** This component is appropriate for most dates.

### When to consider something else

- **Consider a date picker for scheduling.** If users are trying to schedule something, the [date picker](date-picker.md) might make more sense. Be sure to also provide an option for text entry as well.

### Usability guidance

- **Label each field.** Be sure each field is properly labelled — some countries enter dates in day, month, year order
- **Avoid select elements for day or year.** It may be tempting to switch all or some of these text fields to select elements, but these tend to be more difficult to use than text inputs.

### Accessibility guidance

Test the memorable date component in your own project.

The design system tested the memorable date component for accessibility. You should test your implementation, too.

[Use memorable date accessibility tests](#accessibility-tests)

- **Follow input guidance.** These text fields should follow the accessibility [guidelines for all text inputs](text-input.md).
- **Don’t auto-advance focus.** Do not use JavaScript to auto advance the focus from one field to the next. This makes it difficult for keyboard-only users to navigate and correct mistakes.
- **Use “text” instead of “number” inputs.** Research indicates that numeric inputs still carry many usability problems, according to the service team Technology in public service blog.

### Related

- [Date of Birth](../patterns/create-a-user-profile/date-of-birth.md) pattern
- [Phone Number](../patterns/create-a-user-profile/phone-number.md) pattern
- [National Insurance number](../patterns/create-a-user-profile/national-insurance-number.md) pattern

### Using the memorable date component

- The year input is set to accept only a four-digit number while the month and day inputs can accept up to a two-digit number.
- Always use back-end validation on dates for correctness.

#### Memorable date settings

*This component has no settings.*

#### Memorable date variants

*This component has no variants.*

## Package

- **Package usage:** `@forward "ds-memorable-date";`
- **Dependencies:** `service-design-system-fonts`, `ds-form-group`, `ds-input`

## Component semantics contract

Version 1.0 for web services. **Task:** Enter a date of birth from memory. Source: PSDS-DOC-0034 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Group the day, month and year under a shared legend. Label each part and give an example matching the displayed order.

| Trigger | Expected experience | Verification |
|---|---|---|
| Enter each part | The intended unit and value are clear as focus moves through the group. | Exercise this scenario in the host service and compare the observed result. |
| Enter an impossible combination | Retain the parts and identify what needs correcting at the group or relevant field. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0334](#psds-test-0334) — Screen reader announces example text, label or supportive text.
- [PSDS-TEST-0335](#psds-test-0335) — Field labels, date values and formats are announced.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0324"></a>`PSDS-TEST-0324` <a id="psds-req-0347"></a>`PSDS-REQ-0347` **Memorable date display is consistent on mobile devices.** When you view the memorable date component on mobile devices and tablets, it displays in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0325"></a>`PSDS-TEST-0325` <a id="psds-req-0348"></a>`PSDS-REQ-0348` **Memorable date fields announce their purpose.** When you navigate to the select and input fields, you hear that the input expects the day, month, or year.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG21/#identify-input-purpose)

- <a id="psds-test-0326"></a>`PSDS-TEST-0326` <a id="psds-req-0349"></a>`PSDS-REQ-0349` **Element label text and background meet colour contrast requirements.** When you use ANDI or another colour contrast analyzer on memorable date, all labels and text inside elements meet a 4.5:1 WCAG contrast ratio.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0327"></a>`PSDS-TEST-0327` <a id="psds-req-0350"></a>`PSDS-REQ-0350` **Memorable date elements have proper contrast.** When you use a colour contrast analyzer, the contrast between the outline of the select component, text inputs, and select icon is at least 3:1 from their respective surrounding backgrounds.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0328"></a>`PSDS-TEST-0328` <a id="psds-req-0351"></a>`PSDS-REQ-0351` **Touch target size for all clickable elements meets height and width requirements.** The size and spacing of the touch target are at least 24px wide and 24px tall.

  WCAG [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the memorable date component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0329"></a>`PSDS-TEST-0329` <a id="psds-req-0352"></a>`PSDS-REQ-0352` **Using zoom does not obstruct memorable date elements.** When you zoom in to 400%, the content is still visible on the page. There is also no need for horizontal scrolling.

  WCAG [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the memorable date component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the memorable date.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0330"></a>`PSDS-TEST-0330` <a id="psds-req-0353"></a>`PSDS-REQ-0353` **Keyboard actions can access all memorable date functionality.** You can change month, day and year and perform all other functions in a memorable date element using only your keyboard.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0331"></a>`PSDS-TEST-0331` <a id="psds-req-0354"></a>`PSDS-REQ-0354` **Memorable date does not trap keyboard focus.** When you select elements in the memorable date component with a keyboard, you can easily move in and out to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0332"></a>`PSDS-TEST-0332` <a id="psds-req-0355"></a>`PSDS-REQ-0355` **Focus indicator is clearly visible around memorable date elements.** When tabbing through the memorable date, a visible indicator shows where the user is.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

- <a id="psds-test-0333"></a>`PSDS-TEST-0333` <a id="psds-req-0356"></a>`PSDS-REQ-0356` **Tabbing into the memorable date doesn’t trigger a change of context.** When using a keyboard to select elements in the memorable date, there is no change until you activate the component with the enter key or spacebar.

  WCAG [3.2.1 On Focus](https://www.w3.org/TR/WCAG21/#on-focus)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the memorable date component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0334"></a>`PSDS-TEST-0334` <a id="psds-req-0357"></a>`PSDS-REQ-0357` **Screen reader announces example text, label or supportive text.** When interacting with the memorable date with a screen reader, you hear the field labels, text related to the field, and whether or not the field is required.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0335"></a>`PSDS-TEST-0335` <a id="psds-req-0358"></a>`PSDS-REQ-0358` **Field labels, date values and formats are announced.** When using a screen reader and you tab through the memorable date, you can hear field labels (e.g., “Date of birth”), the type of data that’s being requested (e.g., “Month combo box”), and in which format.

  WCAG [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
