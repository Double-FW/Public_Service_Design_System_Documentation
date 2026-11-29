# Input prefix/suffix

Document ID: `PSDS-DOC-0030`

Use input prefixes and suffixes to show symbols or abbreviations that help users enter the right type of information in a form’s text input.

### Reference implementation

These examples show markup, content and states. Map the ds- classes, asset paths and data attributes to the host design system. Implement interactive behaviour in the host and run the accessibility tests against the integrated result.

``` html
<form class="ds-form">
  <label class="ds-label" for="example-input-prefix">Credit card number</label>
  <div class="ds-input-group">
    <div class="ds-input-prefix" aria-hidden="true">
      <svg aria-hidden="true" role="img" focusable="false" class="ds-icon">
        <use href="/assets/icons.svg#credit_card"></use>
      </svg>
    </div>
    <input id="example-input-prefix" class="ds-input" pattern="[0-9]*" inputmode="numeric">
  </div>
  <label class="ds-label" for="example-input-prefix-error">Credit card number (Error)</label>
  <div class="ds-input-group ds-input-group--error">
    <div class="ds-input-prefix" aria-hidden="true">
      <svg aria-hidden="true" role="img" focusable="false" class="ds-icon">
        <use href="/assets/icons.svg#credit_card"></use>
      </svg>
    </div>
    <input id="example-input-prefix-error" class="ds-input" pattern="[0-9]*" inputmode="numeric">
  </div>
</form>
<form class="ds-form">
  <label class="ds-label" for="example-input-suffix">Weight, in pounds</label>
  <div class="ds-input-group ds-input-group--sm">
    <input id="example-input-suffix" class="ds-input" pattern="[0-9]*" inputmode="numeric">
    <div class="ds-input-suffix" aria-hidden="true">lbs.</div>
  </div>
</form>
```

### Code examples

``` html
<form class="ds-form">
  <label class="ds-label" for="example-input-prefix">Credit card number</label>
  <div class="ds-input-group">
    <div class="ds-input-prefix" aria-hidden="true">
      <svg aria-hidden="true" role="img" focusable="false" class="ds-icon">
        <use href="/assets/icons.svg#credit_card"></use>
      </svg>
    </div>
    <input
      id="example-input-prefix"
      class="ds-input"
      pattern="[0-9]*"
      inputmode="numeric"
    />
  </div>
  <label class="ds-label" for="example-input-prefix-error"
    >Credit card number (Error)</label
  >
  <div class="ds-input-group ds-input-group--error">
    <div class="ds-input-prefix" aria-hidden="true">
      <svg aria-hidden="true" role="img" focusable="false" class="ds-icon">
        <use href="/assets/icons.svg#credit_card"></use>
      </svg>
    </div>
    <input
      id="example-input-prefix-error"
      class="ds-input"
      pattern="[0-9]*"
      inputmode="numeric"
    />
  </div>
</form>
<form class="ds-form">
  <label class="ds-label" for="example-input-suffix">Weight, in pounds</label>
  <div class="ds-input-group ds-input-group--sm">
    <input
      id="example-input-suffix"
      class="ds-input"
      pattern="[0-9]*"
      inputmode="numeric"
    />
    <div class="ds-input-suffix" aria-hidden="true">lbs.</div>
  </div>
</form>
```

## Guidance

### When to use the input prefix/suffix component

- **Highlight the type of information.** Prefixes and suffixes are useful when there’s a commonly understood symbol or abbreviation for the type of information the user needs to enter. Some common examples include units of measurement (like lbs or ft), symbols (like \$ or %), or even icons (like showing an eye for password visibility).

- <a id="psds-req-0015"></a>`PSDS-REQ-0015` **Input cannot include units.** Use prefixes and suffixes if the input refers to a unit or currency amount (like a length or dollar amount), but the user’s input must include digits only, not units or a currency symbol.

- **Reduce mental load.** Adding a prefix or suffix can help the user more quickly understand what kind of information is requested.

### When to consider something else

- **Open-ended form fields.** If there aren’t specific parameters around the information the user needs to enter, a prefix or suffix may be incorrect. For example, don’t use a \$ prefix for a form field asking “What’s a fair resolution?” if the user could enter either “\$1,000” or “a full refund” as the answer.

- **Explanation requires additional words.** Don’t use prefixes or suffixes if a symbol or abbreviation is insufficient to convey the meaning. There shouldn’t be any confusion between what type of information a prefix or suffix represents. This is especially true when using icons that could have multiple meanings.

### Usability guidance

- **Follow best practices when using an icon.** If you include an [icon](icon.md) as a prefix or suffix, follow the design system’s icon guidance.

- **Use common abbreviations.** Only use commonly understood abbreviations when indicating a text prefix or suffix. Don’t use the full word.

### Accessibility guidance

Test the input prefix/suffix component in your own project.

The design system tested the input prefix/suffix component for accessibility. You should test your implementation, too.

[Use input prefix/suffix accessibility tests](#accessibility-tests)

- **Hide from screen readers.** Prefixes and suffixes are hidden from screen readers using `aria-hidden`.

- **Use descriptive labels.** Labels should clearly indicate what type of data to enter since prefixes and suffixes are hidden from screen readers. For example, if you’re requesting someone’s height in inches, you have “in.” appear in a suffix, but your form label should say “Height, in inches.”

### Using the input prefix/suffix component

- **Placement matters.** Place the `.ds-input-prefix` element *before* the `.ds-input` element, and place the `.ds-input-suffix` element *after* `.ds-input`. Both elements should be placed inside `.ds-input-group`.

- **Use text or icons.** Input prefixes and suffixes can accept either plain text or [icons](icon.md).

- **Use validation styles.** Place [input validation classes](#input-prefixsuffix-variants) on `ds-input-group`.

#### Input prefix/suffix settings

*This component has no settings.*

#### Input prefix/suffix variants

| Variant                    | Description                                                                                                                                                                |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `.ds-input-group--error`   | Displays an input group error state.                                                                                                                                       |
| `.ds-input-group--success` | Displays an input group success state.                                                                                                                                     |
| `.ds-input-group--[width]` | Displays an input group at a specific width. Accepts `2xs` (5ex), `xs` (9ex), `sm` or `small` (13ex), `md` or `medium` (20ex), `lg` (30ex), `xl` (40ex), and `2xl` (50ex). |

## Package

- **Package usage:** `@forward "ds-input-prefix-suffix";`
- **Dependencies:** `ds-input`, `ds-icon`

## Component semantics contract

Version 1.0 for web services. **Task:** Enter an amount with the correct units. Source: PSDS-DOC-0030 at `ab8621e2e9326e5ca323046429fa7aa69f5dbf0a`.

Use a labelled input whose label or description communicates the currency or unit. Keep decorative repeated symbols out of the accessible name.

| Trigger | Expected experience | Verification |
|---|---|---|
| Focus the field | The person can identify the expected quantity and unit before typing. | Exercise this scenario in the host service and compare the observed result. |
| Review the entered value | The value retains its meaning when read aloud, enlarged or presented without visual alignment. | Repeat the journey through this state and record any difference. |

Use these component checks alongside the two scenarios:

- [PSDS-TEST-0301](#psds-test-0301) — Screen reader announces text, label or supportive text.
- [PSDS-TEST-0302](#psds-test-0302) — Each icon has a consistent meaning across pages.

Record the chosen variant, local decisions and build evidence using the [contract template](../templates/component-semantics-contract.md#copy-into-the-service-specification).

## Accessibility tests

Run these checks on a representative page using the component. Include each supported variant and record the observed result and test environment.

### General tests

- <a id="psds-test-0291"></a>`PSDS-TEST-0291` <a id="psds-req-0314"></a>`PSDS-REQ-0314` **Display is consistent in mobile views.** When you view the input prefix-suffix component on mobile devices, it displays in both portrait and landscape orientation with no loss of functionality.

  WCAG [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)

- <a id="psds-test-0292"></a>`PSDS-TEST-0292` <a id="psds-req-0315"></a>`PSDS-REQ-0315` **Colour alone is not used to convey information.** When viewing an input prefix-suffix, you do not have to rely on colour alone to understand part of its meaning.

  WCAG [1.4.1 Use of colour](https://www.w3.org/TR/WCAG21/#use-of-color)

- <a id="psds-test-0293"></a>`PSDS-TEST-0293` <a id="psds-req-0316"></a>`PSDS-REQ-0316` **Input prefix suffix meets colour contrast requirements.** When you view the input prefix suffix on a page and use ANDI or colour contrast analyzer to look at the hex colours, contrast between the button background and text is at least 4.5:1.

  WCAG [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)

- <a id="psds-test-0294"></a>`PSDS-TEST-0294` <a id="psds-req-0317"></a>`PSDS-REQ-0317` **Input prefix-suffix elements have proper contrast.** When you use a colour contrast analyzer, the contrast between the outline of the text field, text inputs, and icons are at least 3:1 from their respective surrounding backgrounds.

  WCAG [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)

- <a id="psds-test-0295"></a>`PSDS-TEST-0295` <a id="psds-req-0318"></a>`PSDS-REQ-0318` **Labels or instructions are provided.** Clear, concise instructions on the type and format of required data is visible above the input prefix-suffix.

  WCAG [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)

### Zoom magnification tests

#### How to test with zoom magnification

1.  Navigate to a page on your website where the input prefix/suffix component is used.
2.  Enlarge the view of your screen to 200%.
3.  Once zoomed, use a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Use one of the following methods to control screen magnification in your browser:

1.  **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen. Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `ctrl` + `0`.)
2.  **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen. (To reset the zoom to the original value, click `command` + `0`.)
3.  **Browser settings**: Customise your browser settings to display pages at 200%.

- <a id="psds-test-0296"></a>`PSDS-TEST-0296` <a id="psds-req-0319"></a>`PSDS-REQ-0319` **Content remains visible and functional when screen is magnified.** When you zoom in to 200%, text stays in position inside the text field, and the input prefix-suffix icon or text retains its position inside the field.

  WCAG [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)

### Keyboard navigation tests

#### How to test with keyboard navigation

1.  Navigate to a page on your website where the input prefix/suffix component is used.
2.  Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the input prefix/suffix.
3.  Use the testing checklist to make sure all functionality works with keyboard navigation.

------------------------------------------------------------------------

For instruction for using keyboard navigation, use this resource from WebAIM.

- <a id="psds-test-0297"></a>`PSDS-TEST-0297` <a id="psds-req-0320"></a>`PSDS-REQ-0320` **Field can be accessed with keyboard navigation.** Using only a keyboard, you’re able to tab into and out of the text input field associated with the input prefix-suffix.

  WCAG [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)

- <a id="psds-test-0298"></a>`PSDS-TEST-0298` <a id="psds-req-0321"></a>`PSDS-REQ-0321` **Input prefix-suffix does not trap keyboard focus.** When you access the text input area with a keyboard, you can easily move in and out to get to other content.

  WCAG [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)

- <a id="psds-test-0299"></a>`PSDS-TEST-0299` <a id="psds-req-0322"></a>`PSDS-REQ-0322` **Focus indicators are clearly visible.** When you use a keyboard to navigate through the input prefix-suffix, there will be a visible outline or other clear indication around each element where the focus is.

  WCAG [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)

### Screen reader tests

#### How to test with screen readers

1.  Navigate to a page on your website where the input prefix/suffix component is used.
2.  Open a dedicated screen reading app or your operating system screen reader.
3.  Test with both a keyboard and a mouse to complete the tests in the checklist.

------------------------------------------------------------------------

Instructions for setting up the screen reader on your operating system:

1.  Voiceover for Mac: Getting started guide
2.  Narrator for Windows: Complete guide to Narrator

- <a id="psds-test-0300"></a>`PSDS-TEST-0300` <a id="psds-req-0323"></a>`PSDS-REQ-0323` **Images are hidden from screen readers.** When using a screen reader, you hear no indication nor description of an icon.

  **This can only be tested in your implementation of the component.** Be sure to test this in your project.

  WCAG [1.1.1 Non-text content](https://www.w3.org/TR/WCAG21/#non-text-content)

- <a id="psds-test-0301"></a>`PSDS-TEST-0301` <a id="psds-req-0324"></a>`PSDS-REQ-0324` **Screen reader announces text, label or supportive text.** When interacting with the input prefix-suffix with a screen reader, you hear the field labels, text related to the field, and whether or not the field is required.

  WCAG [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)

- <a id="psds-test-0302"></a>`PSDS-TEST-0302` <a id="psds-req-0325"></a>`PSDS-REQ-0325` **Each icon has a consistent meaning across pages.** When you use a screen reader or view a input prefix-suffix icon, the icon’s meaning is the same across all pages.

  WCAG [3.2.4 Consistent identification](https://www.w3.org/TR/WCAG21/#consistent-identification)
